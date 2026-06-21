#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RegisterApplyInfoDTO(AlipayModel):
    apply_id: Optional[str] = None
    apply_time: Optional[str] = None
    audit_remark: Optional[str] = None
    audit_status: Optional[str] = None
    audit_time: Optional[str] = None
    enterprise_alias: Optional[str] = None
    enterprise_email: Optional[str] = None
    enterprise_id: Optional[str] = None
    enterprise_name: Optional[str] = None
    out_biz_no: Optional[str] = None
    parent_enterprise_id: Optional[str] = None
