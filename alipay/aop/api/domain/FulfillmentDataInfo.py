#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ConsultationParam import ConsultationParam
from alipay.aop.api.domain.ExaminationParam import ExaminationParam
from alipay.aop.api.domain.InpatientNursingFulfillmentDetailData import InpatientNursingFulfillmentDetailData
from alipay.aop.api.domain.OfflineEscortFulfillmentDetailData import OfflineEscortFulfillmentDetailData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FulfillmentDataInfo(AlipayModel):
    consultation: Optional[ConsultationParam] = None
    examination: Optional[ExaminationParam] = None
    inpatient_nursing_fulfillment_detail_data: Optional[InpatientNursingFulfillmentDetailData] = None
    offline_escort_fulfillment_detail_data: Optional[OfflineEscortFulfillmentDetailData] = None
