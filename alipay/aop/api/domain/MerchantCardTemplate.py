#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AxfItemAttr import AxfItemAttr
from alipay.aop.api.domain.BreakCostsInfo import BreakCostsInfo
from alipay.aop.api.domain.CardPromoInfo import CardPromoInfo
from alipay.aop.api.domain.CardRejectReasonInfo import CardRejectReasonInfo
from alipay.aop.api.domain.CardTemplateSale import CardTemplateSale
from alipay.aop.api.domain.CardTemplateUse import CardTemplateUse
from alipay.aop.api.domain.LsItemCustomAttr import LsItemCustomAttr
from alipay.aop.api.domain.MoneyCardInfo import MoneyCardInfo
from alipay.aop.api.domain.TimesCardInfo import TimesCardInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantCardTemplate(AlipayModel):
    ax_item_type: Optional[str] = None
    booking_cancel_deadline: Optional[str] = None
    booking_mode: Optional[str] = None
    break_costs_info: Optional[BreakCostsInfo] = None
    card_promo_list: Optional[List[CardPromoInfo]] = None
    card_template_app_id: Optional[str] = None
    card_template_id: Optional[str] = None
    card_template_name: Optional[str] = None
    card_template_status: Optional[str] = None
    card_type: Optional[str] = None
    category_id: Optional[str] = None
    fulfillment_type: Optional[str] = None
    funding_model: Optional[str] = None
    hotline: Optional[str] = None
    image_detail_id_list: Optional[str] = None
    image_detail_url_list: Optional[str] = None
    image_id_list: Optional[str] = None
    image_url_list: Optional[str] = None
    item_attrs: Optional[List[AxfItemAttr]] = None
    item_category_code: Optional[str] = None
    item_custom_attrs: Optional[List[LsItemCustomAttr]] = None
    money_card_info: Optional[MoneyCardInfo] = None
    msg_app_id: Optional[str] = None
    need_order_agreement: Optional[str] = None
    online_sale_switch: Optional[str] = None
    online_show_switch: Optional[str] = None
    out_card_id: Optional[str] = None
    reject_reasons: Optional[List[CardRejectReasonInfo]] = None
    sale_info: Optional[CardTemplateSale] = None
    settle_type: Optional[str] = None
    support_withdraw: Optional[str] = None
    times_card_info: Optional[TimesCardInfo] = None
    use_info: Optional[CardTemplateUse] = None
