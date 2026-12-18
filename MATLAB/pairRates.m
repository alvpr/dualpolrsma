function rate = pairRates(snrDB,sxpd,h,orders,gamma0,beta,receiver,mc)
%PAIRRATES Sum rate for one user pair and power split.
% orders = [common QAM, private 1, private 2]. Negative orders mean PAM.
% beta is user 2's fraction of the remaining private power.
P = 10.^(snrDB/10); % unit complex noise variance
theta = atan(10.^(-sxpd/20));
co = h.*cos(theta);
cross = h.*sin(theta);
power = [gamma0 (1-gamma0)*[1-beta beta]];
C = sqrt(power(1))*alphabet(orders(1));
A = sqrt(power(2))*alphabet(orders(2));
B = sqrt(power(3))*alphabet(orders(3));
if orders(3)<0
    B = 1i*B;
end
AB = reshape(A.'+B,1,[]);
common = zeros(2,numel(P));
private = common;
for u = 1:2
    if u==1
        desired=A; interference=B;
    else
        desired=B; interference=A;
    end
    switch receiver
        case 'SIC'
            % Rotate the common observation to remove its co-polar phase.
            common(u,:) = information(C,AB,co(u),cross(u)*mc.phase(:,1),P,mc);
            private(u,:) = information(desired,interference,co(u),co(u),P,mc);
        case 'non-SIC'
            % Model cross-polar leakage as Gaussian. Same-polarization
            % private interference retains its discrete distribution.
            Pc = P./(1+cross(u)^2*(1-gamma0)*P);
            Pp = P./(1+cross(u)^2*gamma0*P);
            common(u,:) = information(C,0,co(u),0,Pc,mc);
            private(u,:) = information(desired,interference,co(u),co(u),Pp,mc);
        case 'replicas'
            % Equal transmit split and sum of two independent noise terms.
            g = abs(mc.phase*[co(u); cross(u); cross(u); co(u)])/2;
            common(u,:) = information(C,AB,g,g,P,mc);
            private(u,:) = information(desired,interference,g,g,P,mc);
        otherwise
            error('Unknown receiver %s',receiver)
    end
    if u==1 && co(1)==co(2) && cross(1)==cross(2) && ...
            orders(2)==orders(3) && power(2)==power(3)
        % Equal users have the same averaged rates by rotation symmetry.
        common(2,:)=common(1,:);
        private(2,:)=private(1,:);
        break
    end
end
rate = min(common,[],1)+sum(private,1);
end

function X = alphabet(M)
if M==1
    X=0;
    return
elseif M<0
    X=1+M:2:-M-1;
else
    a=1-sqrt(M):2:sqrt(M)-1;
    X=reshape(a.'+1i*a,1,[]);
end
X=X/sqrt(mean(abs(X).^2));
end

function I = information(X,U,g,f,P,mc)
% I(X;Y) for Y=sqrt(P)*(gX+fU)+Z. Average over transmitted pairs
% in balanced cycles. Sum exactly over all candidate pairs at the decoder.
I=zeros(size(P));
if all(X==0), return, end
M=numel(X); K=numel(U);
N=numel(mc.z);
for first=1:2048:N
    ix=first:min(first+2047,N);
    k=ix.'-1;
    a=g; b=f;
    if ~isscalar(g), a=g(ix); end
    if ~isscalar(f), b=f(ix); end
    % Order candidates cyclically so column one is the transmitted X.
    dx=a.*(X(mod(k,M)+1).'-X(mod(k+(0:M-1),M)+1));
    du=b.*(reshape(U(mod(floor(k/M),K)+1),[],1)-U);
    d=reshape(dx+reshape(du,[],1,K),numel(ix),[]);
    z=mc.z(ix);
    for j=1:numel(P)
        % The transmitted candidate always has exponent -|z|^2.
        L=exp(-abs(z+sqrt(P(j))*d).^2);
        I(j)=I(j)+sum(log2(sum(L(:,1:M:end),2)./sum(L,2)));
    end
end
I=log2(M)+I/N;
end
