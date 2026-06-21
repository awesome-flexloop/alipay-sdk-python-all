#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ActivityInfoModifyDTO import ActivityInfoModifyDTO
from alipay.aop.api.domain.AttrExtInfoDTO import AttrExtInfoDTO
from alipay.aop.api.domain.BookingInfoDTO import BookingInfoDTO
from alipay.aop.api.domain.ContactInfoDTO import ContactInfoDTO
from alipay.aop.api.domain.GoodsInfoModifyDTO import GoodsInfoModifyDTO
from alipay.aop.api.domain.MiniReceiverAddressInfoDTO import MiniReceiverAddressInfoDTO
from alipay.aop.api.domain.PriceInfoModifyDTO import PriceInfoModifyDTO
from alipay.aop.api.domain.SendOrderContactInfoDTO import SendOrderContactInfoDTO
from alipay.aop.api.domain.TicketInfoModifyDTO import TicketInfoModifyDTO
from alipay.aop.api.domain.TourInfoDTO import TourInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniOrderDeliveryModifyModel(AlipayModel):
    activity_infos: Optional[List[ActivityInfoModifyDTO]] = None
    address_info: Optional[MiniReceiverAddressInfoDTO] = None
    attr_ext_info_list: Optional[List[AttrExtInfoDTO]] = None
    booking_info: Optional[BookingInfoDTO] = None
    contact_info: Optional[ContactInfoDTO] = None
    item_infos: Optional[List[GoodsInfoModifyDTO]] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    order_inspect_price: Optional[str] = None
    out_order_id: Optional[str] = None
    price_info: Optional[PriceInfoModifyDTO] = None
    reason_code: Optional[str] = None
    send_order_contact_info: Optional[SendOrderContactInfoDTO] = None
    status: Optional[str] = None
    ticket_infos: Optional[List[TicketInfoModifyDTO]] = None
    tour_info: Optional[TourInfoDTO] = None
    user_confirm_price: Optional[str] = None
    user_id: Optional[str] = None
