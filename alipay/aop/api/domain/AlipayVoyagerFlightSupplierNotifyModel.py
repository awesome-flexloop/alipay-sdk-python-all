#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.VoyagerOrderRebookInfo import VoyagerOrderRebookInfo
from alipay.aop.api.domain.VoyagerSegmentOfPassengersCancelledInfo import VoyagerSegmentOfPassengersCancelledInfo
from alipay.aop.api.domain.VoyagerSegmentOfPassengersChangedInfo import VoyagerSegmentOfPassengersChangedInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayVoyagerFlightSupplierNotifyModel(AlipayModel):
    event_type: Optional[str] = None
    occurrence_time: Optional[str] = None
    order_id: Optional[str] = None
    rebook_info: Optional[VoyagerOrderRebookInfo] = None
    refund_id: Optional[str] = None
    segment_of_passengers_cancelled: Optional[List[VoyagerSegmentOfPassengersCancelledInfo]] = None
    segment_of_passengers_changed: Optional[List[VoyagerSegmentOfPassengersChangedInfo]] = None
    segment_of_passengers_refund_info: Optional[List[VoyagerSegmentOfPassengersCancelledInfo]] = None
