#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AgreementSignInfoDTO import AgreementSignInfoDTO
from alipay.aop.api.domain.AllocAmountInfoDTO import AllocAmountInfoDTO
from alipay.aop.api.domain.ContactInfoDTO import ContactInfoDTO
from alipay.aop.api.domain.CreditInfoDTO import CreditInfoDTO
from alipay.aop.api.domain.FundAuthFreezeInfoDTO import FundAuthFreezeInfoDTO
from alipay.aop.api.domain.LogisticsInfoDTO import LogisticsInfoDTO
from alipay.aop.api.domain.MiniBusinessParamsDTO import MiniBusinessParamsDTO
from alipay.aop.api.domain.MiniOrderAddressInfoDTO import MiniOrderAddressInfoDTO
from alipay.aop.api.domain.MiniOrderDetailDTO import MiniOrderDetailDTO
from alipay.aop.api.domain.MiniOrderExtInfoDTO import MiniOrderExtInfoDTO
from alipay.aop.api.domain.MiniReceiverAddressInfoDTO import MiniReceiverAddressInfoDTO
from alipay.aop.api.domain.PromoDetailInfoDTO import PromoDetailInfoDTO
from alipay.aop.api.domain.RoyaltyInfo import RoyaltyInfo
from alipay.aop.api.domain.ShopInfoDTO import ShopInfoDTO
from alipay.aop.api.domain.StagePayPlanDTO import StagePayPlanDTO
from alipay.aop.api.domain.SubMerchantDTO import SubMerchantDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniOrderCreateModel(AlipayModel):
    address_info: Optional[MiniReceiverAddressInfoDTO] = None
    agreement_sign_info: Optional[AgreementSignInfoDTO] = None
    alloc_amount_info: Optional[AllocAmountInfoDTO] = None
    business_params: Optional[MiniBusinessParamsDTO] = None
    buyer_id: Optional[str] = None
    buyer_logon_id: Optional[str] = None
    buyer_open_id: Optional[str] = None
    confirm_timeout_express: Optional[str] = None
    contact_info: Optional[ContactInfoDTO] = None
    credit_info: Optional[CreditInfoDTO] = None
    default_receiving_address: Optional[MiniReceiverAddressInfoDTO] = None
    delivery_detail: Optional[LogisticsInfoDTO] = None
    ext_info: Optional[MiniOrderExtInfoDTO] = None
    fund_auth_freeze_info: Optional[FundAuthFreezeInfoDTO] = None
    memo: Optional[str] = None
    merchant_biz_type: Optional[str] = None
    order_detail: Optional[MiniOrderDetailDTO] = None
    out_order_id: Optional[str] = None
    path: Optional[str] = None
    promo_detail_info: Optional[PromoDetailInfoDTO] = None
    royalty_info: Optional[RoyaltyInfo] = None
    seller_id: Optional[str] = None
    send_address_info: Optional[MiniOrderAddressInfoDTO] = None
    service_provider_model: Optional[str] = None
    service_type: Optional[str] = None
    shop_info: Optional[ShopInfoDTO] = None
    source_id: Optional[str] = None
    stage_pay_plans: Optional[List[StagePayPlanDTO]] = None
    sub_merchant: Optional[SubMerchantDTO] = None
    timeout_express: Optional[str] = None
    title: Optional[str] = None
    trade_app_id: Optional[str] = None
