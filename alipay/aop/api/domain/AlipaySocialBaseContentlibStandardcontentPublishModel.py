#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AmapPoiInfo import AmapPoiInfo
from alipay.aop.api.domain.SourceMediaInfo import SourceMediaInfo
from alipay.aop.api.domain.SourceOffer import SourceOffer
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialBaseContentlibStandardcontentPublishModel(AlipayModel):
    permission_status: Optional[str] = None
    poi_info: Optional[AmapPoiInfo] = None
    public_id: Optional[str] = None
    source_author: Optional[str] = None
    source_content: Optional[str] = None
    source_content_debut: Optional[str] = None
    source_link: Optional[str] = None
    source_media_infos: Optional[List[SourceMediaInfo]] = None
    source_music_code: Optional[str] = None
    source_offers: Optional[List[SourceOffer]] = None
    source_publish_date: Optional[str] = None
    source_summary: Optional[str] = None
    source_title: Optional[str] = None
    source_type: Optional[str] = None
