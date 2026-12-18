function panels = simulateFigure(number,N)
%SIMULATEFIGURE Parameters for Figures 1-7. Each row of rates is one curve.
arguments
    number (1,1) double {mustBeInteger,mustBeInRange(number,1,7)}
    N (1,1) double {mustBePositive,mustBeInteger} = 32768
end
assert(mod(N,256)==0,'Use a multiple of 256 for balanced symbol sampling.')
s=RandStream('mt19937ar','Seed',4772);
mc.z=(randn(s,N,1)+1i*randn(s,N,1))/sqrt(2);
mc.phase=exp(2i*pi*rand(s,N,4));
snr=0:2:40;
gamma=[.5 .8 .9];
weak=[1 10^(-10/20)];
low=[4 -2 -2]; high=[16 -4 -4]; single=[16 4 1];
switch number
    case {1,2}
        orders=low;
        if number==2
            orders=high;
        else
            snr=0:2:30;
        end
        levels=[20 10 3];
        for k=1:3
            panels(k)=sweep(snr,[1 1]*levels(k),[1 1],orders,.5); %#ok<AGROW>
        end
    case 3
        panels=sweep(snr,[20 10],[1 1],single,0);
    case 4
        panels(1)=sweep(snr,[20 20],weak,[16 4 4],.9);
        panels(2)=sweep(snr,[3 3],weak,[16 4 4],.9);
    case 5
        levels=0:2:20;
        for k=1:numel(levels)
            p=sweep(15,[1 1]*levels(k),[1 1],low,.5);
            rates(:,k)=p.rates; %#ok<AGROW>
        end
        panels=p;
        panels.x=levels;
        panels.sxpd=levels;
        panels.rates=rates;
    case 6
        gamma=[.8 .9 .95]; % values printed in the Fig. 6 legend
        panels=sweep(snr,[10 10],[1 1],high,.5);
    case 7
        % Equal time shares. Both mixed pairs have identical statistics.
        good=@(rx) pairRates(snr,[20 20],[1 1],high,.5,.5,rx,mc);
        poor=pairRates(snr,[3 3],[1 1],low,.8,.5,'SIC',mc);
        poorCommon=pairRates(snr,[3 3],[1 1],[16 1 1],1,0,'SIC',mc);
        mixed=pairRates(snr,[20 3],[1 1],single,.9,0,'SIC',mc);
        mixedCommon=pairRates(snr,[20 3],[1 1],[64 1 1],1,0,'SIC',mc);
        panels.x=snr;
        panels.sxpd=[20 20 3 3];
        panels.rates=[(good('SIC')+poor)/2; (good('non-SIC')+poorCommon)/2; mixed; mixedCommon];
        panels.labels=["Similar Pol. SIC" "Similar Pol. non-SIC" ...
                       "Different Pol. SIC" "Different Pol. non-SIC"];
end

    function p=sweep(x,d,h,orders,beta)
        p.x=x;
        p.sxpd=d;
        p.rates=[];
        p.labels=strings(1,0);
        second='non-SIC';
        if number==6, second='replicas'; end
        for rx={'SIC',second}
            if number==4 && d(1)==3 && strcmp(rx{1},'non-SIC')
                p.rates(end+1,:)=pairRates(x,d,h,[1 16 16],0,.95,rx{1},mc);
                p.labels(end+1)="non-SIC, private only";
            else
                for a0=gamma
                    p.rates(end+1,:)=pairRates(x,d,h,orders,a0,beta,rx{1},mc);
                    p.labels(end+1)=string(rx{1})+", \gamma_0 = "+a0;
                end
            end
        end
        M=prod(abs(orders));
        p.rates(end+1,:)=pairRates(x,d,h,[M 1 1],1,0,'SIC',mc);
        p.labels(end+1)="Common";
    end
end
