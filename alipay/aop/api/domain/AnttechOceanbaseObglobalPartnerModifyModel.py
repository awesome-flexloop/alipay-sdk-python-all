#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.UpdatePartnerRequest import UpdatePartnerRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalPartnerModifyModel(AlipayModel):
    update_partner_request: Optional[UpdatePartnerRequest] = None
