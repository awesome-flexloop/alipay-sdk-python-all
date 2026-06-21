#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InstAccountElementsDTO import InstAccountElementsDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFincoreFunddsAccountWitnessCreateModel(AlipayModel):
    account_principal_type: Optional[str] = None
    account_type: Optional[str] = None
    external_entity_id: Optional[str] = None
    inst_account_elements: Optional[InstAccountElementsDTO] = None
    memo: Optional[str] = None
    operator: Optional[str] = None
    product_code: Optional[str] = None
    user_id: Optional[str] = None
