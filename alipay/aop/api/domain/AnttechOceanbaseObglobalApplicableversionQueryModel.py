#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ObArtifactVersionQueryRequest import ObArtifactVersionQueryRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalApplicableversionQueryModel(AlipayModel):
    query_applicable_version_request: Optional[ObArtifactVersionQueryRequest] = None
