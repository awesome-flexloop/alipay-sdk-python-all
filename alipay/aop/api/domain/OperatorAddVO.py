#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OperatorContactVO import OperatorContactVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OperatorAddVO(AlipayModel):
    biz_type: Optional[str] = None
    contacts: Optional[List[OperatorContactVO]] = None
    logon_id: Optional[str] = None
    logon_id_type: Optional[str] = None
    logon_password: Optional[str] = None
    main_ip_role_id: Optional[str] = None
    main_ip_role_type: Optional[str] = None
    name: Optional[str] = None
    nick_name: Optional[str] = None
    role_codes: Optional[str] = None
    tenant_id: Optional[str] = None
