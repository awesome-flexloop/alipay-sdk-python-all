#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GfacConsolidationEntryLineDTO(AlipayModel):
    biz_bill_nos_map: Optional[str] = None
    biz_elements: Optional[str] = None
    direction: Optional[str] = None
    is_fa_entry: Optional[str] = None
    is_ma_entry: Optional[str] = None
    line_desc: Optional[str] = None
    line_no: Optional[str] = None
    ma_coa_type: Optional[str] = None
    ma_segments_str: Optional[str] = None
    orig_amount: Optional[str] = None
    segments_str: Optional[str] = None
    sob_amount: Optional[str] = None
    title_code: Optional[str] = None
