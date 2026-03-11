

#include <bur/plctypes.h>
#include <SYS_lib.h>
#include <String.h>


#ifdef _DEFAULT_INCLUDES
	#include <AsDefault.h>
#endif

void _INIT ProgramInit(void)
{

	//12345678901234567890123! Achtung max. Länge für Logbucheintrag
	// <AUTO_INSERT>



}
void _CYCLIC ProgramCyclic(void)
{
	
	int i=0;
	BOOL modulefailurepresent=0;
	STRING tmp[50];
	
	
	for (i=0;i<=InstanceCount;i++)
	{
		//Modul offline
		if(IOMonitor[i].PortState==0)
		{
			//Sammelstörung setzen...
			modulefailurepresent = 1;

			//Neuwertbildung...
			if(IOMonitor[i].PortState != IOMonitor[i].PortState_old)
			{
				IOMonitor[i].PortStateFailures++;
				
				strcpy(tmp,IOMonitor[i].Name);
				strcat(tmp," Offline!");
				
				ERRxwarning(0xC350,i,tmp);
			}
		}
		else if (IOMonitor[i].PortState > 0 && IOMonitor[i].PortState != IOMonitor[i].PortState_old)
		{
			//Modul wieder online
			strcpy(tmp,IOMonitor[i].Name);
			strcat(tmp," Online.");
			ERRxwarning(0xC350,i,tmp);
		}
		
		IOMonitor[i].PortState_old =  IOMonitor[i].PortState;
	}
	
	//Sammelstörung Modulfehler setzr...
	ModuleFailurePresent = modulefailurepresent;
}

void _EXIT ProgramExit(void)
{	
	// Insert code here
	
}