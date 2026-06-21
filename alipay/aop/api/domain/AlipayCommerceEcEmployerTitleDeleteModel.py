#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcEmployerTitleDeleteModel(AlipayModel):
    enterprise_id: Optional[str] = None
    tax_register_no: Optional[str] = None
    title_id: Optional[str] = None
