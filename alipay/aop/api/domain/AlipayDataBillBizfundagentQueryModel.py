#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataBillBizfundagentQueryModel(AlipayModel):
    account_book_id: Optional[str] = None
    agreement_no: Optional[str] = None
    agreement_type: Optional[str] = None
    end_time: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    start_time: Optional[str] = None
