#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundTransAacollectBatchCreateModel(AlipayModel):
    batch_memo: Optional[str] = None
    channel: Optional[str] = None
    ext_param: Optional[str] = None
    limit_items_total: Optional[str] = None
    pay_amount_single: Optional[str] = None
    pay_amount_total: Optional[str] = None
    payee_user_id: Optional[str] = None
    payer_user_ids: Optional[str] = None
    real_items_total: Optional[str] = None
    show_items_total: Optional[str] = None
    source: Optional[str] = None
