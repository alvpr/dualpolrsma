function reproduce(numbers,N)
%REPRODUCE Generate selected figures and numerical results in figures/.
% reproduce() runs all seven. Example: reproduce([1 5]).
if nargin<1, numbers=1:7; end
if nargin<2, N=32768; end
out=fullfile(fileparts(mfilename('fullpath')),'figures');
if ~isfolder(out), mkdir(out); end
for number=numbers(:).'
    fprintf('Simulating Figure %d with %d samples...\n',number,N)
    panels=simulateFigure(number,N);
    base=fullfile(out,sprintf('Fig%d',number));
    save([base '.mat'],'panels','N','number')
    plotFigure(number,panels,base)
end
end
