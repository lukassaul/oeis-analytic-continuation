add(9175,'(1/2)*sum_{r in Z} (-1)^r*I_(2|r|)(1)*(exp(2*z*Log(1+2*r*i))+exp(2*z*Log(-1+2*r*i)))','Entire; principal Log of each nonzero base, including Log(-1)=i*pi.','laurent')
add(9184,'(1/2)*sum_{k in Z} I_|k|(1)*i^k*(exp(z*Log(1+k*i))+exp(z*Log(-1+k*i)))','Entire; principal fixed logs, Log(-1)=i*pi; bases nonzero.','laurent')
add(9179,'H(z)','Entire; H(z)=exp(i*pi*z)*(exp(1)*Gamma(z+1,1)+exp(-1)*Gamma(z+1,-1))/2. Fixed upper path from -1 to1 avoiding0, then positive ray.','incomplete-gamma')
add(9178,'(C(z)+z*C(z-1)+H(z))/2','Entire; C(z)=(1+exp(i*pi*z))/2; H is A009179 upper-path expression.','incomplete-gamma')

add(9209,'sum_{k in Z} I_|k|(1)*(-i)^k*exp(z*Log(-1+k*i))','Entire; principal fixed logs, Log(-1)=i*pi.','laurent')

add(9281,'(1+z+G(z))/2','Entire; G(z)=exp(i*pi*z-1)*Gamma(z+1,-1), upper path avoiding0.','incomplete-gamma')
add(9282,'sum_{k in Z} I_|k|(1)*(-i)^k*exp(z*Log(1+k*i))','Entire; fixed principal logs of nonzero bases.','laurent')
add(9294,'sum_{j=1,2} A_j*exp(z*Log(lambda_j)+1/lambda_j)*Gamma(z+1,1/lambda_j)','Entire; lambda1=(-1+i)/2,A1=(1-i)/2, lambda2/A2 conjugates; fixed principal logs/paths for arguments -1±i avoid0.','incomplete-gamma')
