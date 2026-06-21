#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssetBillInfo(AlipayModel):
    amount: Optional[str] = None
    asset_amount: Optional[str] = None
    asset_id: Optional[str] = None
    asset_type: Optional[str] = None
    bill_no: Optional[str] = None
    biz_dt: Optional[str] = None
    biz_from: Optional[str] = None
    biz_no: Optional[str] = None
    biz_type: Optional[str] = None
    camp_id: Optional[str] = None
    out_bill_no: Optional[str] = None
    partner_settle_id: Optional[str] = None
    partner_settle_id_type: Optional[str] = None
    status: Optional[str] = None
    trans_dt: Optional[str] = None
    user_id: Optional[str] = None
