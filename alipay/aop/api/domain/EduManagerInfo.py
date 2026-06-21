#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EduNodeInfo import EduNodeInfo
from alipay.aop.api.domain.EduPlaceInfo import EduPlaceInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EduManagerInfo(AlipayModel):
    employee_no: Optional[str] = None
    inst_id: Optional[str] = None
    manager_id: Optional[str] = None
    manager_type: Optional[str] = None
    mobile: Optional[str] = None
    name: Optional[str] = None
    node_list: Optional[List[EduNodeInfo]] = None
    place_list: Optional[List[EduPlaceInfo]] = None
    roster_id: Optional[str] = None
