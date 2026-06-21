#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.NDeviceWorkAttach import NDeviceWorkAttach
from alipay.aop.api.domain.NDeviceWorkPosition import NDeviceWorkPosition
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpNdeviceWorkBindModel(AlipayModel):
    device_sn: Optional[str] = None
    device_type: Optional[str] = None
    device_work_attachment: Optional[List[NDeviceWorkAttach]] = None
    device_work_position: Optional[NDeviceWorkPosition] = None
    open_id: Optional[str] = None
    out_biz_id: Optional[str] = None
    related_device_sn: Optional[str] = None
    user_id: Optional[str] = None
