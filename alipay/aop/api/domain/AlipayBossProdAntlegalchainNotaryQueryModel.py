#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdAntlegalchainNotaryQueryModel(AlipayModel):
    app_code: Optional[str] = None
    business_unique_id: Optional[str] = None
    token_key: Optional[str] = None
