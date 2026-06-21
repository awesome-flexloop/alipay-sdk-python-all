#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseTestplatformTaskSyncModel(AlipayModel):
    branch: Optional[str] = None
    commit_id: Optional[str] = None
    fail_msg: Optional[str] = None
    result_type: Optional[str] = None
    task_id: Optional[str] = None
    task_status: Optional[str] = None
    test_case_result: Optional[str] = None
    test_info: Optional[str] = None
