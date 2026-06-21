#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BizfmcgGoods import BizfmcgGoods
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceGoodsVoucherBatchqueryModel(AlipayModel):
    goods_list: Optional[BizfmcgGoods] = None
    isv_pid: Optional[str] = None
    merchant_pid: Optional[str] = None
