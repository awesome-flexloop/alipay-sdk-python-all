#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GoodsDetailDTO import GoodsDetailDTO
from alipay.aop.api.domain.VoucherUseDetailInfo import VoucherUseDetailInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingActivityOrdervoucherUseModel(AlipayModel):
    activity_id: Optional[str] = None
    biz_dt: Optional[str] = None
    goods_detail: Optional[List[GoodsDetailDTO]] = None
    merchant_access_mode: Optional[str] = None
    out_biz_no: Optional[str] = None
    real_shop_id: Optional[str] = None
    store_id: Optional[str] = None
    total_fee: Optional[str] = None
    trade_channel: Optional[str] = None
    trade_no: Optional[str] = None
    voucher_code: Optional[str] = None
    voucher_use_detail_info: Optional[VoucherUseDetailInfo] = None
