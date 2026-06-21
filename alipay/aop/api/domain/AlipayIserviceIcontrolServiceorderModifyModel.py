#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CustomeServiceInboundUpdateDTO import CustomeServiceInboundUpdateDTO
from alipay.aop.api.domain.CustomeServiceOutBoundUpdateDTO import CustomeServiceOutBoundUpdateDTO
from alipay.aop.api.domain.ServiceTicketUpdateDTO import ServiceTicketUpdateDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceIcontrolServiceorderModifyModel(AlipayModel):
    csi_payload: Optional[CustomeServiceInboundUpdateDTO] = None
    cso_payload: Optional[CustomeServiceOutBoundUpdateDTO] = None
    dispatch_mode: Optional[str] = None
    order_type: Optional[str] = None
    origin_service_uniq_code: Optional[str] = None
    service_uniq_code: Optional[str] = None
    source_id: Optional[str] = None
    source_sys: Optional[str] = None
    st_payload: Optional[ServiceTicketUpdateDTO] = None
    tnt_inst_id: Optional[str] = None
