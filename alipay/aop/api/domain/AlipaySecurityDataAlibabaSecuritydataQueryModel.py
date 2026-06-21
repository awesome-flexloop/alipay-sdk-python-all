#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityDataAlibabaSecuritydataQueryModel(AlipayModel):
    biz_id: Optional[str] = None
    open_id: Optional[str] = None
    service_name: Optional[str] = None
    system_name: Optional[str] = None
    table_name: Optional[str] = None
    umid: Optional[str] = None
    user_id: Optional[str] = None
