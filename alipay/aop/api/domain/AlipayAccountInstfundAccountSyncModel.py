#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InstAccountDTO import InstAccountDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayAccountInstfundAccountSyncModel(AlipayModel):
    inst_account: Optional[InstAccountDTO] = None
