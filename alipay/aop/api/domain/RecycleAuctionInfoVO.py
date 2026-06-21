#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RecycleAuctionBidInfoVO import RecycleAuctionBidInfoVO
from alipay.aop.api.domain.RecycleAuctionBuyerInfoVO import RecycleAuctionBuyerInfoVO
from alipay.aop.api.domain.RecycleAuctionDeliveryInfoVO import RecycleAuctionDeliveryInfoVO
from alipay.aop.api.domain.RecycleAuctionMerchantInfoVO import RecycleAuctionMerchantInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleAuctionInfoVO(AlipayModel):
    auction_bid_info_list: Optional[RecycleAuctionBidInfoVO] = None
    auction_buyer_info: Optional[RecycleAuctionBuyerInfoVO] = None
    auction_delivery_info: Optional[RecycleAuctionDeliveryInfoVO] = None
    auction_merchant_info: Optional[RecycleAuctionMerchantInfoVO] = None
    auction_price: Optional[str] = None
    auction_status: Optional[str] = None
    delivery_amount: Optional[str] = None
    fee_amount: Optional[str] = None
    user_amount: Optional[str] = None
