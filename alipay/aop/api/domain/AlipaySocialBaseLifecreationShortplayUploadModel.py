#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ShortPlaySourceMediaInfo import ShortPlaySourceMediaInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialBaseLifecreationShortplayUploadModel(AlipayModel):
    public_id: Optional[str] = None
    source_content: Optional[str] = None
    source_media_infos: Optional[List[ShortPlaySourceMediaInfo]] = None
    source_title: Optional[str] = None
