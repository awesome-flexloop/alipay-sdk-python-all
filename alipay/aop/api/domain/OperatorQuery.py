#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OperatorQuery(AlipayModel):
    id: Optional[str] = None
    id_type: Optional[str] = None
    logon_id_type: Optional[str] = None
    main_ip_role_id: Optional[str] = None
    main_ip_role_type: Optional[str] = None
    open_id: Optional[str] = None
