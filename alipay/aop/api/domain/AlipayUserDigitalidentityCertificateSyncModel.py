#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserDigitalidentityCertificateSyncModel(AlipayModel):
    apply_info_verify_mode: Optional[str] = None
    certificate_id: Optional[str] = None
    certificate_instance_code: Optional[str] = None
    ext_info: Optional[str] = None
    open_id: Optional[str] = None
    status: Optional[str] = None
    sync_token: Optional[str] = None
    user_apply_cert_no: Optional[str] = None
    user_apply_cert_type: Optional[str] = None
    user_id: Optional[str] = None
    user_name: Optional[str] = None
