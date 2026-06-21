#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalDeptSyncModel(AlipayModel):
    dept_name: Optional[str] = None
    dept_no: Optional[str] = None
    master_work_no: Optional[str] = None
    parent_dept_id: Optional[str] = None
    parent_path: Optional[str] = None
    status: Optional[str] = None
