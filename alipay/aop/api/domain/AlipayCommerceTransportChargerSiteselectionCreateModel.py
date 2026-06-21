#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SiteSelectionParam import SiteSelectionParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportChargerSiteselectionCreateModel(AlipayModel):
    site_selection_param: Optional[SiteSelectionParam] = None
    template_code: Optional[str] = None
