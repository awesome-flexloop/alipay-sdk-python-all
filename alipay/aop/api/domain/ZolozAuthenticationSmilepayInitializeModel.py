#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FaceExtParams import FaceExtParams
from alipay.aop.api.domain.FaceMachineInfo import FaceMachineInfo
from alipay.aop.api.domain.FaceMerchantInfo import FaceMerchantInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZolozAuthenticationSmilepayInitializeModel(AlipayModel):
    apdid_token: Optional[str] = None
    app_name: Optional[str] = None
    app_version: Optional[str] = None
    base_ver: Optional[str] = None
    bio_meta_info: Optional[str] = None
    device_model: Optional[str] = None
    device_type: Optional[str] = None
    ext_info: Optional[FaceExtParams] = None
    machine_info: Optional[FaceMachineInfo] = None
    merchant_info: Optional[FaceMerchantInfo] = None
    os_version: Optional[str] = None
    remote_log_id: Optional[str] = None
    zim_ver: Optional[str] = None
