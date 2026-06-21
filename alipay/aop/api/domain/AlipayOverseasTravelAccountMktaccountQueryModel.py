#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CnAccountDTO import CnAccountDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasTravelAccountMktaccountQueryModel(AlipayModel):
    cn_accounts: Optional[List[CnAccountDTO]] = None
