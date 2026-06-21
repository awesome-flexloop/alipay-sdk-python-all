#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiRelateMatterDTO(AlipayModel):
    consult_contract_code: Optional[str] = None
    gmt_create: Optional[str] = None
    matter_code: Optional[str] = None
    matter_name: Optional[str] = None
    out_contract_code: Optional[str] = None
