#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcAccountingentityInfoModifyModel(AlipayModel):
    accounting_entity_code: Optional[str] = None
    accounting_entity_id: Optional[str] = None
    accounting_entity_name: Optional[str] = None
    enterprise_id: Optional[str] = None
