#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.QYBMapInfo import QYBMapInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserQuanyibaoPointdeductSubmitModel(AlipayModel):
    alipay_biz_no: Optional[str] = None
    alipay_user_id: Optional[str] = None
    deduct_status: Optional[str] = None
    ext_info_list: Optional[List[QYBMapInfo]] = None
    open_id: Optional[str] = None
    third_biz_no: Optional[str] = None
    third_user_id: Optional[str] = None
