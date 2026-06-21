#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.NOrderTagBindResp import NOrderTagBindResp
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpNorderdevicePositionBindModel(AlipayModel):
    device_sn: Optional[str] = None
    ext_param: Optional[NOrderTagBindResp] = None
    operate: Optional[str] = None
    operator_id: Optional[str] = None
    operator_name: Optional[str] = None
    operator_phone: Optional[str] = None
    operator_time: Optional[str] = None
    position_id: Optional[str] = None
    user_open_id: Optional[str] = None
