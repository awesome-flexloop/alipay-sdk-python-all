#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TrafficAirTicketPassengerEncryptedInfo import TrafficAirTicketPassengerEncryptedInfo
from alipay.aop.api.domain.TrafficAirticketOrderCommodityInfo import TrafficAirticketOrderCommodityInfo
from alipay.aop.api.domain.TrafficAirticketOrderDiscountInfo import TrafficAirticketOrderDiscountInfo
from alipay.aop.api.domain.TrafficAirticketOrderPassengerInfo import TrafficAirticketOrderPassengerInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportAirticketOrderSyncModel(AlipayModel):
    amount: Optional[str] = None
    biz_scene: Optional[str] = None
    biz_type: Optional[str] = None
    buyer_openid: Optional[str] = None
    buyer_uid: Optional[str] = None
    commission_channel: Optional[str] = None
    commodity_info_list: Optional[List[TrafficAirticketOrderCommodityInfo]] = None
    create_time: Optional[str] = None
    discount_amount: Optional[str] = None
    discount_info_list: Optional[List[TrafficAirticketOrderDiscountInfo]] = None
    link_page: Optional[str] = None
    modified_time: Optional[str] = None
    ori_out_biz_no: Optional[str] = None
    out_biz_no: Optional[str] = None
    passenger_info_encrypted_list: Optional[List[TrafficAirTicketPassengerEncryptedInfo]] = None
    passenger_info_list: Optional[List[TrafficAirticketOrderPassengerInfo]] = None
    pay_amount: Optional[str] = None
    source_channel: Optional[str] = None
    source_channel_id: Optional[str] = None
    status: Optional[str] = None
    status_desc: Optional[str] = None
    trade_no: Optional[str] = None
