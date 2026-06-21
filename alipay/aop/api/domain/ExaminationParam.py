#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FulfillmentItemPdfInfo import FulfillmentItemPdfInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExaminationParam(AlipayModel):
    item_id_to_pdf: Optional[List[FulfillmentItemPdfInfo]] = None
