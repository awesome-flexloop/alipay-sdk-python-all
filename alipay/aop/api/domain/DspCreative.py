#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DspAppDownload import DspAppDownload
from alipay.aop.api.domain.DspCreativeElement import DspCreativeElement
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DspCreative(AlipayModel):
    app_download: Optional[List[DspAppDownload]] = None
    creative_elements: Optional[List[DspCreativeElement]] = None
    creative_id: Optional[str] = None
    creative_tags: Optional[str] = None
    deeplink_url: Optional[str] = None
    end_date: Optional[str] = None
    start_date: Optional[str] = None
    target_url: Optional[str] = None
    template_id: Optional[str] = None
    trade_id: Optional[str] = None
