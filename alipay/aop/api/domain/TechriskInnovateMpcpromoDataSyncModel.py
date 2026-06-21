#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MpcpromoGoodsList import MpcpromoGoodsList
from alipay.aop.api.domain.MpcpromoShopList import MpcpromoShopList
from alipay.aop.api.domain.MpcpromoVoucherList import MpcpromoVoucherList
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TechriskInnovateMpcpromoDataSyncModel(AlipayModel):
    data_list: Optional[List[MpcpromoGoodsList]] = None
    data_type: Optional[str] = None
    industry: Optional[str] = None
    shop_list: Optional[List[MpcpromoShopList]] = None
    voucher_list: Optional[List[MpcpromoVoucherList]] = None
