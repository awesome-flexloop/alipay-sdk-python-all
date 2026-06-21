#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CameraInfo import CameraInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMsaasMediarecogAivisionstoredShopApplyModel(AlipayModel):
    camera_infos: Optional[List[CameraInfo]] = None
    device_sn: Optional[str] = None
    isv_pid: Optional[str] = None
    shop_name: Optional[str] = None
    shop_pid: Optional[str] = None
