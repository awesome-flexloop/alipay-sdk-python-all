#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AvailablePeriodInfo import AvailablePeriodInfo
from alipay.aop.api.domain.BuyerNotesInfo import BuyerNotesInfo
from alipay.aop.api.domain.IntroductionInfo import IntroductionInfo
from alipay.aop.api.domain.ItemDishInfo import ItemDishInfo
from alipay.aop.api.domain.ItemPackageInfo import ItemPackageInfo
from alipay.aop.api.domain.UnavailablePeriodInfo import UnavailablePeriodInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringItemModifyModel(AlipayModel):
    auth_code: Optional[str] = None
    available_periods: Optional[List[AvailablePeriodInfo]] = None
    buyer_notes: Optional[BuyerNotesInfo] = None
    category_id: Optional[str] = None
    cover: Optional[str] = None
    external_code_inventory_id: Optional[str] = None
    external_code_template_id: Optional[str] = None
    gmt_end: Optional[str] = None
    gmt_start: Optional[str] = None
    inventory: Optional[str] = None
    item_dishes: Optional[List[ItemDishInfo]] = None
    item_display_channel: Optional[str] = None
    item_id: Optional[str] = None
    item_packages: Optional[List[ItemPackageInfo]] = None
    latest_notice: Optional[str] = None
    memo: Optional[str] = None
    merchant_introduction: Optional[IntroductionInfo] = None
    operator_type: Optional[str] = None
    original_price: Optional[str] = None
    package_notes: Optional[str] = None
    picture_details: Optional[str] = None
    price: Optional[str] = None
    request_id: Optional[str] = None
    shop_ids: Optional[str] = None
    sku_id: Optional[str] = None
    subject: Optional[str] = None
    taobao_cover_image: Optional[str] = None
    ticket_display_mode: Optional[str] = None
    unavailable_periods: Optional[List[UnavailablePeriodInfo]] = None
    validity_period: Optional[str] = None
    weight: Optional[str] = None
