#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcEnterpriseRegisterapplyQueryModel(AlipayModel):
    apply_id: Optional[str] = None
    enterprise_email: Optional[str] = None
    enterprise_name: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
