#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EnterpriseInfoDTO(AlipayModel):
    account_id: Optional[str] = None
    activate: Optional[str] = None
    auth_level: Optional[str] = None
    auth_status: Optional[str] = None
    auth_time: Optional[str] = None
    enterprise_alias: Optional[str] = None
    enterprise_alias_audit_status: Optional[str] = None
    enterprise_code: Optional[str] = None
    enterprise_email: Optional[str] = None
    enterprise_id: Optional[str] = None
    enterprise_name: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    iot_group_id: Optional[str] = None
    iot_logic_group_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    platform_code: Optional[str] = None
    platform_out_id: Optional[str] = None
    sign_status: Optional[str] = None
    status: Optional[str] = None
