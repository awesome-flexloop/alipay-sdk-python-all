#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ActivityInfoDTO import ActivityInfoDTO
from alipay.aop.api.domain.AttrExtInfoDTO import AttrExtInfoDTO
from alipay.aop.api.domain.EffectiveDatesDTO import EffectiveDatesDTO
from alipay.aop.api.domain.ItemInstallmentInfoDTO import ItemInstallmentInfoDTO
from alipay.aop.api.domain.RentGoodsInfoDTO import RentGoodsInfoDTO
from alipay.aop.api.domain.RentInfoDTO import RentInfoDTO
from alipay.aop.api.domain.TicketInfoDTO import TicketInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MiniGoodsDetailInfoDTO(AlipayModel):
    activity_info: Optional[ActivityInfoDTO] = None
    attr_ext_info_list: Optional[List[AttrExtInfoDTO]] = None
    body: Optional[str] = None
    categories_tree: Optional[str] = None
    effective_dates: Optional[List[EffectiveDatesDTO]] = None
    goods_category: Optional[str] = None
    goods_id: Optional[str] = None
    goods_name: Optional[str] = None
    goods_type: Optional[str] = None
    image_material_id: Optional[str] = None
    item_brand: Optional[str] = None
    item_cnt: Optional[str] = None
    item_condition: Optional[str] = None
    item_discount: Optional[str] = None
    item_fineness: Optional[str] = None
    item_fineness_grade: Optional[str] = None
    item_installment_info: Optional[ItemInstallmentInfoDTO] = None
    max_sale_price: Optional[str] = None
    min_sale_price: Optional[str] = None
    out_item_id: Optional[str] = None
    out_sku_id: Optional[str] = None
    platform_item_version_id: Optional[str] = None
    price_mode: Optional[str] = None
    rent_goods_info: Optional[RentGoodsInfoDTO] = None
    rent_info: Optional[RentInfoDTO] = None
    sale_price: Optional[str] = None
    sale_real_price: Optional[str] = None
    show_url: Optional[str] = None
    submit_order_callback_item_ext_str: Optional[str] = None
    ticket_info: Optional[TicketInfoDTO] = None
