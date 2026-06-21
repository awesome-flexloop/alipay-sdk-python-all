#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceBillDingstaffbizorderQueryModel(AlipayModel):
    biz_trans_id: Optional[str] = None
    biz_type: Optional[str] = None
    direction: Optional[str] = None
    gmt_date_end: Optional[str] = None
    gmt_date_start: Optional[str] = None
    last_id: Optional[str] = None
    order_id: Optional[str] = None
    page_size: Optional[str] = None
    title: Optional[str] = None
    virtual_user_id: Optional[str] = None
