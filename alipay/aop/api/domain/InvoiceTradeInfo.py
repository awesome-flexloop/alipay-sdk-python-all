#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InvoiceItemQueryOpenModel import InvoiceItemQueryOpenModel
from alipay.aop.api.domain.InvoiceTradeFundItem import InvoiceTradeFundItem
from alipay.aop.api.domain.InvoiceTradeGoodsItem import InvoiceTradeGoodsItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvoiceTradeInfo(AlipayModel):
    alipay_trade_no: Optional[str] = None
    create_trade_date: Optional[str] = None
    einv_trade_id: Optional[str] = None
    goods_name: Optional[str] = None
    invoice_content: Optional[List[InvoiceItemQueryOpenModel]] = None
    m_name: Optional[str] = None
    m_short_name: Optional[str] = None
    merchant_id: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    payment_trade_date: Optional[str] = None
    real_amount: Optional[str] = None
    sub_m_name: Optional[str] = None
    sub_m_short_name: Optional[str] = None
    trade_amount: Optional[str] = None
    trade_fund_list: Optional[List[InvoiceTradeFundItem]] = None
    trade_goods_list: Optional[List[InvoiceTradeGoodsItem]] = None
    trade_no: Optional[str] = None
    user_id: Optional[str] = None
