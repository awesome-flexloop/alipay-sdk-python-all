#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CustomeServiceInboundCreateDTO import CustomeServiceInboundCreateDTO
from alipay.aop.api.domain.CustomeServiceOutboundCreateDTO import CustomeServiceOutboundCreateDTO
from alipay.aop.api.domain.FirstSloved import FirstSloved
from alipay.aop.api.domain.Satisfaction import Satisfaction
from alipay.aop.api.domain.ServiceTicketCreateDTO import ServiceTicketCreateDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceIcontrolServiceorderCreateModel(AlipayModel):
    csi_order_data: Optional[CustomeServiceInboundCreateDTO] = None
    cso_order_data: Optional[CustomeServiceOutboundCreateDTO] = None
    dispatch_mode: Optional[str] = None
    first_sloved: Optional[FirstSloved] = None
    order_time: Optional[str] = None
    order_type: Optional[str] = None
    origin_service_uniq_code: Optional[str] = None
    satisfaction: Optional[Satisfaction] = None
    service_uniq_code: Optional[str] = None
    source_id: Optional[str] = None
    source_sys: Optional[str] = None
    st_order_data: Optional[ServiceTicketCreateDTO] = None
    tnt_inst_id: Optional[str] = None
