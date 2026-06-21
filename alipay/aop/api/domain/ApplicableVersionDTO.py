#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ObArtifacOnlineVersionQueryResponse import ObArtifacOnlineVersionQueryResponse
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApplicableVersionDTO(AlipayModel):
    other_online_versions: Optional[List[ObArtifacOnlineVersionQueryResponse]] = None
    standard_online_versions: Optional[List[ObArtifacOnlineVersionQueryResponse]] = None
