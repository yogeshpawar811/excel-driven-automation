from framework.engine import execute
import warnings

def execute_with_evidence(case,base,session,page,db,directory):
    try:
        return execute(case,base,session,page,db)
    except Exception:
        try:
            directory.mkdir(parents=True,exist_ok=True)
            page.screenshot(path=str(directory/(case["id"]+".png")))
        except Exception as error:
            warnings.warn("Screenshot capture failed: "+str(error))
        raise
