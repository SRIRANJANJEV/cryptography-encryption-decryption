#include<stdio.h>
int main()
{
    int a,b,c,sum;
    float avg;
    printf("enter three numbers:");
    scanf("%d%d%d",&a,&b,&c);
    sum=a+b+c;
    avg=sum/3;
    printf("sum=%d",sum);
    printf("average=%f",avg);
    return 0;
}
