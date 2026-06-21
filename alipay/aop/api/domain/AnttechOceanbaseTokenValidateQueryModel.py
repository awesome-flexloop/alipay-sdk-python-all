#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseTokenValidateQueryModel(AlipayModel):
    id_card_no: Optional[str] = None
    user_token: Optional[str] = None
