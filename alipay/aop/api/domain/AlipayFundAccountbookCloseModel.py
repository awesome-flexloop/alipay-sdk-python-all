#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AccountCloseBusinessParams import AccountCloseBusinessParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundAccountbookCloseModel(AlipayModel):
    account_book_id: Optional[str] = None
    business_params: Optional[AccountCloseBusinessParams] = None
    scene_code: Optional[str] = None
