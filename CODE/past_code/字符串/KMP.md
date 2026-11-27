```cpp
#include<iostream>
#include<string>
#include<vector>
using namespace std;
vector<int>get_next(const string&s){
    vector<int>next(s.size());
    if (s.size()==1)return {-1};
    else {next[0]=-1;next[1]=0;}
    int i=2,cn=0;
    while (i<s.size()){
        if (s[cn]==s[i-1])next[i++]=++cn;
        else if (cn>0)cn=next[cn];
        else next[i++]=0;
    }
    return next;
}
int kmp(const string&s1,const string&s2){
    auto next=get_next(s2);
    int c1=0,c2=0;
    while (c1<s1.size()&&c2<s2.size()){
        if (s1[c1]==s2[c2]){c1++;c2++;}
        else if (c2>0)c2=next[c2];
        else c1++;
    }
    return c2==s2.size()?c1-c2:-1;
}
int main(){
    string s1,s2;
    cin>>s1>>s2;
    cout<<kmp(s1,s2)<<endl;
}
```

