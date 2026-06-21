#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceAdDmpCreateModel(AlipayModel):
    alipay_pid: Optional[str] = None
    behavior_types: Optional[str] = None
    biz_token: Optional[str] = None
    crowd_id: Optional[str] = None
    crowd_name: Optional[str] = None
    data_type: Optional[str] = None
    device_ids: Optional[str] = None
    expiry_time: Optional[str] = None
    if_end: Optional[str] = None
    open_time: Optional[str] = None
    operate_type: Optional[str] = None
    principal_tag: Optional[str] = None
    uuid: Optional[str] = None
