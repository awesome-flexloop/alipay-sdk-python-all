#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BizInfoMap import BizInfoMap
from alipay.aop.api.domain.OtherInfo import OtherInfo
from alipay.aop.api.domain.TargetPoint import TargetPoint
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RobbyOpenTaskCreateModel(AlipayModel):
    biz_info_list: Optional[List[BizInfoMap]] = None
    biz_no: Optional[str] = None
    ext_info: Optional[OtherInfo] = None
    scene: Optional[str] = None
    sn: Optional[str] = None
    sub_biz_no: Optional[str] = None
    target_point: Optional[TargetPoint] = None
    task_type: Optional[str] = None
    time_out: Optional[str] = None
