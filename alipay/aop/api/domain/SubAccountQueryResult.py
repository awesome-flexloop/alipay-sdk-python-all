#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubAccountQueryResult(AlipayModel):
    account_no: Optional[str] = None
    alipay_virtual_id: Optional[str] = None
    out_fin_inst_abbreviation: Optional[str] = None
    source_uid: Optional[str] = None
    status: Optional[str] = None
    sub_account_no: Optional[str] = None
