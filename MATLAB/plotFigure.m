function plotFigure(number,panels,base)
%PLOTFIGURE Render a result returned by simulateFigure or saved by reproduce.
if nargin<3
    base=fullfile(fileparts(mfilename('fullpath')),'figures',sprintf('Fig%d',number));
end
if number==4
    rows=2; cols=1;
else
    rows=1; cols=numel(panels);
end
width=700;
if cols==3, width=1530; end
fig=figure('Visible','off','Color','w','Position',[40 40 width 465*rows]);
cleanup=onCleanup(@() close(fig));
layout=tiledlayout(fig,rows,cols,'Padding','compact','TileSpacing','compact');
for k=1:numel(panels)
    p=panels(k);
    ax=nexttile(layout);
    hold(ax,'on')
    red=[.83 .11 .13]; blue=[.06 .24 .8]; green=[0 .52 .17];
    colors=[red;red;red;blue;blue;blue;green];
    markers='ov*ov*s';
    if number==4 && k==2
        colors=colors([1:4 7],:); markers='ov*os';
    elseif number==7
        colors=[blue;blue;red;red]; markers='ovov';
    end
    lines=gobjects(1,numel(p.labels));
    for j=1:numel(p.labels)
        lines(j)=plot(ax,p.x,p.rates(j,:),'--','Color',colors(j,:),'Marker',markers(j), ...
            'LineWidth',1.25,'MarkerSize',6,'DisplayName',p.labels(j));
    end
    grid(ax,'on'); box(ax,'on')
    set(ax,'FontSize',11,'GridAlpha',.25)
    xlim(ax,[p.x(1) p.x(end)])
    ymax=[4 8 6 8 4 8 6];
    ymin=0;
    if number==1 && k<3, ymin=min(p.rates,[],'all'); end
    if number==5, ymin=2; end
    ylim(ax,[ymin ymax(number)])
    ylabel(ax,'R_{sum} (bps/Hz)')
    xlabel(ax,'SNR (dB)')
    if number==5
        xlabel(ax,'SXPD_1 = SXPD_2 (dB)')
    elseif numel(panels)>1
        title(ax,sprintf('(%c)  SXPD_1 = SXPD_2 = %g dB',96+k,p.sxpd(1)))
    end
    location='southeast';
    if number==4 && k==2, location='northwest'; end
    if numel(lines)==7, lines=lines([1 2 3 7 4 5 6]); end
    legend(ax,lines,'Location',location,'NumColumns',2,'FontSize',9)
end
exportgraphics(layout,[base '.png'],'Resolution',200)
exportgraphics(layout,[base '.pdf'],'ContentType','vector')
end
