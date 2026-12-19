import sys; sys.path.insert(0,'.')
import teacher, admin, money
teacher.build_teacher(); admin.build_admin(); money.build_money()

import linkbtn; print('linked', linkbtn.apply('out'))
