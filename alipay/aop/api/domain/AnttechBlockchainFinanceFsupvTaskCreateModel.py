#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceFsupvTaskCreateModel(AlipayModel):
    fund_supv_product_code: Optional[str] = None
    obj_number: Optional[str] = None
    obj_trade_end: Optional[str] = None
    obj_trade_install_amount: Optional[str] = None
    obj_trade_no: Optional[str] = None
    obj_trade_settle_period_type: Optional[str] = None
    obj_trade_start: Optional[str] = None
    obj_trade_type: Optional[str] = None
    obj_type: Optional[str] = None
    request_no: Optional[str] = None
    supervised_id_number: Optional[str] = None
    supervised_id_type: Optional[str] = None
    supervised_name: Optional[str] = None
    supervisor_id_number: Optional[str] = None
    supervisor_id_type: Optional[str] = None
    supervisor_name: Optional[str] = None
