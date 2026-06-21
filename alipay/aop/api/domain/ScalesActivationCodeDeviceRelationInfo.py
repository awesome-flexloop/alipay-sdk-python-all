#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ScalesActivationCodeDeviceRelationInfo(AlipayModel):
    activation_code: Optional[str] = None
    bind_type: Optional[str] = None
    biz_tid: Optional[str] = None
    isv_tid: Optional[str] = None
    operate_time: Optional[str] = None
    relation_type: Optional[str] = None
    white_operate_type: Optional[str] = None
