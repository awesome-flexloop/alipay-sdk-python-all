#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BuyerInfoDTO import BuyerInfoDTO
from alipay.aop.api.domain.RentItemInfoDTO import RentItemInfoDTO
from alipay.aop.api.domain.RentPriceInfoDTO import RentPriceInfoDTO
from alipay.aop.api.domain.RentReceiverAddressInfoDTO import RentReceiverAddressInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRentLoanConsultModel(AlipayModel):
    address_info: Optional[RentReceiverAddressInfoDTO] = None
    buyer_id: Optional[str] = None
    buyer_info: Optional[BuyerInfoDTO] = None
    buyer_open_id: Optional[str] = None
    consult_invest_pid_list: Optional[str] = None
    item_infos: Optional[RentItemInfoDTO] = None
    order_id: Optional[str] = None
    out_order_id: Optional[str] = None
    price_info: Optional[RentPriceInfoDTO] = None
