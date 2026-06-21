#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OperatorAccountVO import OperatorAccountVO
from alipay.aop.api.domain.OperatorContactVO import OperatorContactVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OperatorBasicInfo(AlipayModel):
    accounts: Optional[List[OperatorAccountVO]] = None
    biz_type: Optional[str] = None
    contacts: Optional[List[OperatorContactVO]] = None
    logon_id: Optional[str] = None
    logon_id_type: Optional[str] = None
    name: Optional[str] = None
    nick_name: Optional[str] = None
    operator_id: Optional[str] = None
    rel_ip_role_id: Optional[str] = None
    rel_ip_role_type: Optional[str] = None
    role_codes: Optional[str] = None
    status: Optional[str] = None
    tenant_id: Optional[str] = None
    type: Optional[str] = None
