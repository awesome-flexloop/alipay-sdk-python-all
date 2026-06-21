#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ScenicAuditInfo(AlipayModel):
    audit_msg: Optional[str] = None
    audit_status: Optional[str] = None
    import_gmt_create: Optional[str] = None
    outer_id_isv: Optional[str] = None
    outer_id_zfb: Optional[str] = None
    scenic_app_id: Optional[str] = None
    scenic_id: Optional[str] = None
