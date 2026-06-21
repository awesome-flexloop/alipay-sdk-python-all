#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayAssetPointAccountlogQueryModel(AlipayModel):
    account_date_begin: Optional[str] = None
    account_date_end: Optional[str] = None
    page_number: Optional[str] = None
    page_size: Optional[str] = None
    sub_trans_code: Optional[str] = None
    trans_code: Optional[str] = None
    user_symbol: Optional[str] = None
    user_symbol_type: Optional[str] = None
